public class VulnerableTest {
    public void doGet(HttpServletRequest request, HttpServletResponse response) {
        String input = request.getParameter("id");
        String query = "SELECT * FROM users WHERE id = '" + input + "'";
        // La IA debería detectar que concatenar 'input' directamente es peligroso
        executeSQL(query);
    }
}
